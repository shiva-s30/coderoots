from config.schema import ReportSchema

class ReportValidator:
  """Validate the report generated with the `ReportSchema`"""
  def __init__(self, report: dict) -> None:
    self.report = report
    self.__validated_model = None

  @property
  def validated_model(self):
    try:
      self.__validated_model = ReportSchema.model_validate(self.report)
    except Exception as ex:
      print(ex)
    return self.__validated_model
